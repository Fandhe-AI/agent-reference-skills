---
source: https://docs.aws.amazon.com/lambda/latest/dg/snapstart-uniqueness.html
---

# Handling uniqueness with Lambda SnapStart

## Signature / Usage

When invocations scale up on a SnapStart function, Lambda uses a single initialized snapshot to resume multiple execution environments. If your initialization code generates unique content that is included in the snapshot, then the content might not be unique when it is reused across execution environments. To maintain uniqueness when using SnapStart, you must generate unique content after initialization. This includes unique IDs, unique secrets, and entropy that's used to generate pseudorandomness.

We recommend the following best practices to help you maintain uniqueness in your code. For Java functions, Lambda also provides an open-source [SnapStart scanning tool](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-uniqueness.html#snapstart-scanning) to help check for code that assumes uniqueness. If you generate unique data during the initialization phase, then you can use a [runtime hook](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks.html) to restore uniqueness. With runtime hooks, you can run specific code immediately before Lambda takes a snapshot or immediately after Lambda resumes a function from a snapshot.

### Avoid saving state that depends on uniqueness during initialization

During the [initialization phase](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html#runtimes-lifecycle-ib) of your Event Function, avoid caching data that's intended to be unique, such as generating a unique ID for logging or setting seeds for random functions. Instead, we recommend that you generate unique data or set seeds for random functions inside your function handler—or use a [runtime hook](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks.html).

The following examples demonstrate how to generate a UUID in the Event Function handler.

#### Python

**Example – Generating a unique ID in Event Function handler**  

```python
import uuid

unique_id = None

def lambda_handler(event, context):
    global unique_id
    if not unique_id:
        unique_id = str(uuid.uuid4())

    print("Unique ID: ", unique_id)

    return "Hello, World!"
```

### Use cryptographically secure pseudorandom number generators (CSPRNGs)

When SnapStart is enabled, Lambda takes a snapshot of your function's execution environment including all application and system memory. This means the internal state of every random number generator (RNG) is preserved exactly as it was at snapshot time, along with any random bytes that your application or its dependencies have already generated and stored in memory buffers.

When Lambda restores an execution environment from a snapshot, it reseeds the kernel random number generator from `/dev/random` and `/dev/urandom` with fresh entropy. Software that reads random numbers directly from these devices maintains randomness with SnapStart.

If your application depends on randomness, we recommend that you use cryptographically secure random number generators (CSPRNGs). In addition to the AL provided OpenSSL, the Lambda managed runtimes that support SnapStart (Java version 11\+, Python version 3.12\+, and .NET version 8\+), include the following built-in CSPRNGs:
- **Java:** `java.security.SecureRandom`
- **Python:** `random.SystemRandom`
- **.NET:** `System.Security.Cryptography.RandomNumberGenerator`

> [!NOTE]
> For [Go Lambda runtime](https://docs.aws.amazon.com/lambda/latest/dg/lambda-golang.html) no changes are required if your functions use the standard library's `crypto/rand`, which is snapstart-compatible by default.

When you package your function as a container image, your base image determines uniqueness compatibility with SnapStart:
- **A Lambda base image for a managed runtime** (Java version 11\+, Python version 3.12\+, and .NET version 8\+) – Compatible with SnapStart as described above.
- **The provided.al2023 base image** – Compatible if your programming language runtime obtains entropy from `/dev/random`, `/dev/urandom`, or the SnapStart-compatible build of OpenSSL (openssl-snapsafe-libs) listed in the [Amazon Linux 2023 package list](https://docs.aws.amazon.com/linux/al2023/release-notes/all-packages.html). If your runtime relies on other entropy sources, follow the steps described in the "Your own base image" section below.
- **Your own base image** – Audit your cryptographic libraries and use a post-restore [runtime hook](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks.html) to discard any cached random number generator (RNG) state or buffered random bytes, ensuring the library reads fresh entropy from the system after restore. For example, Rust functions that use `rand::rngs::ThreadRng` must call `reseed()` after restore. We recommend that you build using a Lambda base image whenever possible. In particular, if your base image includes its own version of OpenSSL or an OpenSSL fork (such as BoringSSL or LibreSSL), either switch to the provided.al2023 base image, which includes a SnapStart-compatible build of OpenSSL (openssl-snapsafe-libs), or use [AWS libcrypto (AWS-LC)](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-uniqueness.html#snapstart-csprng-minimum-versions).

#### Minimum supported library versions

AWS cryptography libraries automatically maintain randomness with SnapStart beginning with the minimum versions specified in the following table. If you use these libraries with your Lambda Event Functions, make sure that you use the following minimum versions or later versions:

| Library | Minimum supported version (x86) | Minimum supported version (ARM) | 
| --- | --- | --- | 
| AWS libcrypto (AWS-LC) | 1.16.0 | 1.30.0 | 
| AWS libcrypto FIPS | 2.0.13 | 2.0.13 | 

If you package the preceding cryptographic libraries with your Lambda Event Functions as transitive dependencies through the following libraries, make sure that you use the following minimum versions or later versions:

| Library | Minimum supported version (x86) | Minimum supported version (ARM) | 
| --- | --- | --- | 
| AWS SDK for Java 2.x | 2.23.20 | 2.26.12 | 
| AWS Common Runtime for Java | 0.29.8 | 0.29.25 | 
| Amazon Corretto Crypto Provider | 2.4.1 | 2.4.1 | 
| Amazon Corretto Crypto Provider FIPS | 2.4.1 | 2.4.1 | 

The following examples demonstrate how to use CSPRNGs to guarantee unique number sequences even when the function is restored from a snapshot.

#### Python

**Example – random.SystemRandom**  

```python
import json
import random

secure_rng = random.SystemRandom()

def lambda_handler(event, context):
    random_numbers = [secure_rng.random() for _ in range(10)]
    
    for number in random_numbers:
        print(number)
    
    return "Hello, World!"
```

### SnapStart scanning tool (Java only)

Lambda provides a scanning tool for Java to help you check for code that assumes uniqueness. The SnapStart scanning tool is an open-source [SpotBugs](https://spotbugs.github.io/) plugin that runs a static analysis against a set of rules. The scanning tool helps identify potential code implementations that might break assumptions regarding uniqueness. For installation instructions and a list of checks that the scanning tool performs, see the [aws-lambda-snapstart-java-rules](https://github.com/aws/aws-lambda-snapstart-java-rules) repository on GitHub.

To learn more about handling uniqueness with SnapStart, see [Starting up faster with AWS Lambda SnapStart](https://aws.amazon.com/blogs/compute/starting-up-faster-with-aws-lambda-snapstart/) on the AWS Compute Blog.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/snapstart-uniqueness.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/snapstart-uniqueness.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Adapted (not in the official docs): the Python example of generating a unique value in the handler used a millisecond timestamp as a random seed (two environments resumed from one snapshot can produce the same value, and the range is only 10,000 values); it now generates a UUID with `uuid.uuid4()` in the handler.
- Dropped languages: Java, .NET (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Adapted (not in the official docs): in-page links of the form `(#fragment)` were changed to `(<this page URL>#fragment)` so that the fragments stay valid in this page layout.

## Related

- [README](./README.md)
- [Lambda SnapStart runtime hooks for Python](./snapstart-runtime-hooks-python.md)
- [Maximize Lambda SnapStart performance](./snapstart-best-practices.md)
