---
source: https://docs.aws.amazon.com/sdkref/latest/guide/common-runtime.html
---

# AWS Common Runtime (CRT) libraries

## Signature / Usage

The AWS Common Runtime (CRT) libraries are a base library of the SDKs. The CRT is a modular family of independent packages, written in C. Each package provides good performance and minimal footprint for different required functionalities. These functionalities are common and shared across all SDKs providing better code reuse, optimization, and accuracy. The packages are:
- [`awslabs/aws-c-auth`](https://github.com/awslabs/aws-c-auth): AWS client-side authentication (standard credential providers and signing (sigv4))
- [`awslabs/aws-c-cal`](https://github.com/awslabs/aws-c-cal): Cryptographic primitive types, hashes (MD5, SHA256, SHA256 HMAC), signers, AES
- [`awslabs/aws-c-common`](https://github.com/awslabs/aws-c-common): Basic data structures, threading/synchronization primitive types, buffer management, stdlib-related functions
- [`awslabs/aws-c-compression`](https://github.com/awslabs/aws-c-compression): Compression algorithms (Huffman encoding/decoding)
- [`awslabs/aws-c-event-stream`](https://github.com/awslabs/aws-c-event-stream): Event stream message processing (headers, prelude, payload, crc/trailer), remote procedure call (RPC) implementation over event streams
- [`awslabs/aws-c-http`](https://github.com/awslabs/aws-c-http): C99 implementation of the HTTP/1.1 and HTTP/2 specifications
- [`awslabs/aws-c-io`](https://github.com/awslabs/aws-c-io): Sockets (TCP, UDP), DNS, pipes, event loops, channels, SSL/TLS
- [`awslabs/aws-c-iot`](https://github.com/awslabs/aws-c-iot): C99 implementation of AWS IoT cloud services integration with devices
- [`awslabs/aws-c-mqtt`](https://github.com/awslabs/aws-c-mqtt): Standard, lightweight messaging protocol for the Internet of Things (IoT)
- [`awslabs/aws-c-s3`](https://github.com/awslabs/aws-c-s3): C99 library implementation for communicating with the Amazon S3 service, designed for maximizing throughput on high bandwidth Amazon EC2 instances
- [`awslabs/aws-c-sdkutils`](https://github.com/awslabs/aws-c-sdkutils): A utilities library for parsing and managing AWS profiles
- [`awslabs/aws-checksums`](https://github.com/awslabs/aws-checksums): Cross-platform hardware-accelerated CRC32c and CRC32 with fallback to efficient software implementations
- [`awslabs/aws-lc`](https://github.com/awslabs/aws-lc): General-purpose cryptographic library maintained by the AWS Cryptography team for AWS and their customers, based on code from the Google BoringSSL project and the OpenSSL project
- [`awslabs/s2n`](https://github.com/awslabs/s2n): C99 implementation of the TLS/SSL protocols, designed to be small and fast with security as a priority

The CRT is available through all SDKs except Go and Rust.

### CRT dependencies

The CRT libraries form a complex net of relationships and dependencies. Knowing these relationships is helpful if you need to build the CRT directly from source. However, most users access CRT functionality through their language SDK (such as AWS SDK for C\+\+ or AWS SDK for Java) or their language IoT device SDK (such as AWS IoT SDK for C\+\+ or AWS IoT SDK for Java). In the following diagram, the Language CRT Bindings box refers to the package wrapping the CRT libraries for a specific language SDK. This is a collection of packages of the form `aws-crt-*`, where '\*' is an SDK language (such as [`aws-crt-cpp`](https://github.com/awslabs/aws-crt-cpp) or [`aws-crt-java`](https://github.com/awslabs/aws-crt-java)).

*The following is an illustration of the hierarchical dependencies of the CRT libraries.*

![CRT dependency diagram showing how the individual CRT libraries interrelate with each other.](https://docs.aws.amazon.com/sdkref/latest/guide/images/crt-dependency-graph.png)

Snippet taken from https://docs.aws.amazon.com/cli/latest/userguide/getting-started-source-install.html

```
$ ./configure
checking for a Python interpreter with version >= 3.8... python
checking for python... /Users/username/.envs/env3.11/bin/python
checking for python version... 3.11
checking for python platform... darwin
checking for GNU default python prefix... ${prefix}
checking for GNU default python exec_prefix... ${exec_prefix}
checking for python script directory (pythondir)... ${PYTHON_PREFIX}/lib/python3.11/site-packages
checking for python extension module directory (pyexecdir)... ${PYTHON_EXEC_PREFIX}/lib/python3.11/site-packages
checking for --with-install-type... system-sandbox
checking for --with-download-deps... Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/Users/username/aws-code/aws-cli/./backends/build_system/__main__.py", line 125, in <module>
    main()
  File "/Users/username/aws-code/aws-cli/./backends/build_system/__main__.py", line 121, in main
    parsed_args.func(parsed_args)
  File "/Users/username/aws-code/aws-cli/./backends/build_system/__main__.py", line 49, in validate
    validate_env(parsed_args.artifact)
  File "/Users/username/aws-code/aws-cli/./backends/build_system/validate_env.py", line 68, in validate_env
    raise UnmetDependenciesException(unmet_deps, in_venv)
validate_env.UnmetDependenciesException: Environment requires following Python dependencies:

awscrt (required: ('>=0.12.4', '<0.17.0')) (version installed: None)

We recommend using --with-download-deps flag to automatically create a virtualenv and download the dependencies.

If you want to manage the dependencies yourself instead, run the following pip command:
/Users/username/.envs/env3.11/bin/python -m pip install --prefer-binary 'awscrt>=0.12.4,<0.17.0'

configure: error: "Python dependencies not met."
```

## Notes

- Source: https://docs.aws.amazon.com/sdkref/latest/guide/common-runtime.html (Markdown twin https://docs.aws.amazon.com/sdkref/latest/guide/common-runtime.md; retrieved 2026-12-02; guide Document history latest entry 2026-08-14)
- Mechanical change: heading levels are shifted under the template sections, list markers and link-text spacing are normalized to satisfy markdownlint, and trailing whitespace is removed; the text is unchanged.
- Snippet taken from https://docs.aws.amazon.com/cli/latest/userguide/getting-started-source-install.html (retrieved 2026-12-02): the source page has no code; this is the AWS CLI source-build check that reports the `awscrt` (AWS Common Runtime Python bindings) dependency.
- The source's illustration is kept as an image link to the official documentation; the diagram is not reproduced as text, so the sentences that refer to it describe an image you can only see on the official page.

## Related

- [sdkref](./README.md)
- [What is covered in the AWS SDKs and Tools Reference Guide](./overview.md)
- [Protocol support changes for AWS service clients (part 1 of 2)](./service-protocol-updates-part-1.md)
- [AWS SDKs and Tools maintenance policy](./maint-policy.md)
