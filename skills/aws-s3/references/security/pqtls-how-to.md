---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/pqtls-how-to.html
---

# Configuring hybrid post-quantum TLS for your client

## Signature / Usage

To use PQ-TLS with Amazon S3, your client must support post-quantum key exchange algorithms. Also ensure that your client supports the hybrid approach, which combines traditional elliptic curve cryptography with post-quantum algorithms like ML-KEM (Module-Lattice-Based Key Encapsulation Mechanism).

The specific configuration depends on your client library and programming language. For other SDKs, tools, and platforms, see [Enabling hybrid post-quantum TLS](https://docs.aws.amazon.com/sdkref/latest/guide/pqtls-details.html) in the *AWS SDKs and Tools Reference Guide*.

### Client configuration example: AWS SDK for Java 2

1. Confirm that the request used hybrid post-quantum TLS.

   A successful call doesn't show which key exchange the request used, because clients that prefer post-quantum TLS fall back to classical key exchange if the endpoint doesn't support it. To confirm, look up the `ListBuckets` event in AWS CloudTrail and check the `tlsDetails.keyExchange` field. A value of `X25519MLKEM768` or `SecP256r1MLKEM768` means that the request used hybrid post-quantum TLS. `ListBuckets` is a management event, so it appears in CloudTrail Event history within about 15 minutes, without a trail. For more information, see [Verifying hybrid post-quantum TLS with AWS CloudTrail](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingEncryptionInTransit.PQ-TLS.html#pqtls-verify).

   The following AWS CLI command lists recent `ListBuckets` events with their key exchange. Replace the Region with the Region of your S3 client, and the start time with a time shortly before your test.

   ```bash
   aws cloudtrail lookup-events \
       --region us-east-2 \
       --lookup-attributes AttributeKey=EventName,AttributeValue=ListBuckets \
       --start-time 2026-11-17T14:25:00Z \
       --query 'Events[].CloudTrailEvent' --output text \
     | jq -c '{eventTime, userAgent, keyExchange: .tlsDetails.keyExchange}'
   ```

   Example output:

   ```json
   {"eventTime":"2026-11-17T14:28:24Z","userAgent":"aws-cli/2.40.1 ...","keyExchange":"X25519MLKEM768"}
   ```

#### Test your hybrid post-quantum TLS configuration

Consider running the following tests with hybrid key exchange on your applications that call Amazon S3.
- Run load tests and benchmarks. The hybrid key exchange performs differently than traditional key exchange algorithms. You might need to adjust your connection timeouts to allow for the longer handshake times. If you’re running inside an AWS Lambda function, extend the execution timeout setting.
- Try connecting from different locations. Depending on the network path your request takes, you might discover that intermediate hosts, proxies, or firewalls with deep packet inspection (DPI) block the request. This might result from using the new key exchange groups in the [ClientHello](https://tools.ietf.org/html/rfc5246#section-7.4.1.2) part of the TLS handshake, or from the larger key exchange messages. If you have trouble resolving these issues, work with your security team or IT administrators to update the relevant configuration and unblock the new TLS key exchange groups.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/pqtls-how-to.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/pqtls-how-to.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Omitted: the introduction and steps 1 to 3 of "Client configuration example: AWS SDK for Java 2" (the Maven dependency, the `postQuantumTlsEnabled` client configuration and the `ListBuckets` call), together with the **Important** callout about `.postQuantumTlsEnabled(true)`, because they are Java code and text that only introduces it; step 4, which confirms the key exchange with AWS CloudTrail, is kept.

## Related

- [security](./README.md)
- [Protecting data in transit with encryption](./usingencryptionintransit.md)
- [Using hybrid post-quantum TLS with Amazon S3](./usingencryptionintransit-pq-tls.md)
