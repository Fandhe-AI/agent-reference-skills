---
source: https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/introduction
---

# Apigee troubleshooting playbooks: introduction and index

Apigee troubleshooting playbooks, developed with Apigee Technical Support teams, give quick solutions to errors and other issues in Apigee products. They are intended for readers with a high-level understanding of Apigee and its architecture, and of policies and analytics. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately). It also covers the policy playbooks index (runtime and deployment errors per policy).

## Signature / Usage

Some problems can be diagnosed and solved only by Apigee hybrid users and may require knowledge of internal components such as Cassandra datastores, Message Processors, and Synchronizers. For Apigee, the playbooks specify which steps you can perform and when to contact Google Cloud Customer Care.

The index lists, per playbook, the error message to look for. Example error message shown for the southbound Private Service Connect playbook:

```text
{"fault":{"faultstring":"The Service is temporarily unavailable","detail":{"errorcode":"messaging.adaptors.http.flow.ServiceUnavailable","reason":"TARGET_CONNECT_TIMEOUT"}}}
```

## Options / Props

### Playbooks index (category, playbook, applicability)

| Category | Playbook | Applicable for |
|---|---|---|
| Cassandra | Cassandra TLS certificate verification failure (Apigee CA certificate does not match across clusters) | Apigee hybrid only |
| Cassandra | Troubleshooting Cassandra restore (errors in the restore logs) | Apigee hybrid only |
| Cassandra | Cassandra data replication failure (`CassandraDataReplication` status error during multi-region expansion) | Apigee hybrid only |
| Cassandra | Cassandra Java heap space issues | Apigee hybrid only |
| Cassandra | Cassandra pods not starting in the secondary region (`node already exists`, `FailedPreStopHook`) | Apigee hybrid only |
| Cassandra | Cassandra troubleshooting guide | Apigee hybrid only |
| Automated issue surfacing | No network connectivity between runtime plane and control plane | Apigee hybrid only |
| Automated issue surfacing | Virtual host missing environment group (`AIS_VIRTUALHOST_MISSING_ENVGROUP`) | Apigee hybrid only |
| Automated issue surfacing | Virtual host missing selector (`AIS_VIRTUALHOST_MISSING_SELECTOR`) | Apigee hybrid only |
| Automated issue surfacing | Ingress cert mismatch (`AIS_INGRESS_CERT_MISMATCH`) | Apigee hybrid only |
| Automated issue surfacing | Ingress cert expiry (`AIS_INGRESS_CERT_EXPIREY`) | Apigee hybrid only |
| Automated issue surfacing | Ingress mTLS CA cert expiry (`AIS_INGRESS_MTLS_CA_CERT_EXPIREY`) | Apigee hybrid only |
| Automated issue surfacing | Ingress mTLS CA cert invalid (`AIS_INGRESS_MTLS_CA_CERT_INVALID`) | Apigee hybrid only |
| Automated issue surfacing | MCP mTLS client certificate expiry / invalid (`AIS_MCP_MTLS_CLIENT_CERT_EXPIRY`, `AIS_MCP_MTLS_CLIENT_CERT_INVALID`) | Apigee hybrid only |
| Automated issue surfacing | MCP mTLS CA certificate expiry / invalid (`AIS_MCP_MTLS_CA_CERT_EXPIRY`, `AIS_MCP_MTLS_CA_CERT_INVALID`) | Apigee hybrid only |
| Deployment | API proxy deployments fail with no active runtime pods warning | Apigee hybrid only |
| Deployment | Instance is not reporting status for environment group | Apigee hybrid only |
| Deployment | API proxy deployments fail with apigee-serving-cert is not found or expired | Apigee hybrid only |
| Ingressgateway | API calls fail with timeout errors (`curl: (7) Failed to connect to example.apis.com port 443: Operation timed out`) | Apigee hybrid only |
| Ingressgateway | API Calls failing with TLS errors (`curl: (35) LibreSSL SSL_connect: SSL_ERROR_SYSCALL in connection to example.apis.com:443`) | Apigee hybrid only |
| Ingressgateway / Other | Expand Istio property replica counts to avoid problems when draining Istio nodes (set the minimum replica count for each property to at least `3`) | Apigee hybrid only |
| Logging | Troubleshooting Apigee logs missing from Cloud Logging | Apigee and Apigee hybrid |
| Management/UI | Inconsistent/no data observed for entities in hybrid UI or through Management APIs | Apigee hybrid only |
| Network configuration | Access routing issues with Apigee (TLS handshake fails, `4xx/5xx`) | Apigee and Apigee hybrid |
| Network configuration | Apigee connectivity issue with northbound Private Service Connect (NEG status stays `Pending`) | Apigee only |
| Network configuration | Apigee connectivity issues with southbound Private Service Connect targets (`503`, `TARGET_CONNECT_TIMEOUT`) | Apigee and Apigee hybrid |
| Network configuration | No free IP address space troubleshooting | Apigee and Apigee hybrid |
| Network configuration | 503 Service Unavailable error with TARGET_CONNECT_TIMEOUT (Internet and VPC peering targets) | Apigee |
| Network configuration | 504 Gateway timeout - Target read timeout | Apigee and Apigee hybrid |
| Runtime | API requests fail with TARGET CONNECT HOST NOT REACHABLE error | Apigee and Apigee hybrid |
| Runtime | Troubleshoot private DNS resolution timeouts and SERVFAIL errors (`protocol.http.NoResolvedHost`) | Apigee only |
| Runtime | API requests fail with 502 Bad Gateway "Unexpected EOF at target" error | Apigee and Apigee hybrid |
| Runtime | 503 Service Unavailable - SSL handshake failed (`SslHandshakeFailed`) | Apigee and Apigee hybrid |
| Other | Message processor troubleshooting guide (`Readiness probe failed: HTTP probe failed with statuscode: 500`) | Apigee hybrid only |
| Other | Print build info (`buildinfo` API) | Apigee hybrid only |
| Other | StreamingPull errors 100% (`google.pubsub.vl.Subscriber.StreamingPull`; expected behavior, can be safely ignored) | Apigee hybrid only |
| Other | Troubleshooting Apigee hybrid stuck in creating or releasing state | Apigee hybrid only |
| Other | Immediately delete an Apigee or Apigee hybrid organization (`NO_RETENTION` option) | Apigee and Apigee hybrid |
| Apigee hybrid installation and upgrade | Cassandra Pods in CrashLoopBackOff Status | Apigee hybrid only |
| Apigee hybrid installation and upgrade | Apigee Metrics pods in CrashLoopBackOff status | Apigee hybrid only |
| Apigee hybrid installation and upgrade | Apigee ingress gateway pods show 1 of 2 containers running | Apigee hybrid only |
| Apigee hybrid installation and upgrade | UDCA pod error (UDCA and Connect Agent pods throw a permission issue error) | Apigee hybrid only |
| Apigee hybrid installation and upgrade | Connection resets during TLS handshake for non-SNI clients | Apigee hybrid only |
| Apigee hybrid installation and upgrade | Insufficient Disk Space in Cassandra | Apigee hybrid only |
| Apigee hybrid installation and upgrade | Insufficient CPU (`CrashLoopBackoff` or `FailedScheduling`) | Apigee hybrid only |

### Policy playbooks

Runtime errors occur while a policy executes in an API proxy flow; the flow enters the error state, and you must diagnose, fix and redeploy. Deployment errors occur when you deploy a proxy and Apigee finds a policy misconfigured; deployment stops until you fix it.

| Type | Policies with playbooks |
|---|---|
| Runtime errors | AssignMessage, BasicAuthentication, ExtractVariables, FlowCallout, JavaScript, JSONThreatProtection, JSONtoXML, KeyValueMapOperations, PythonScript, Quota, ResetQuota, ServiceCallout, SpikeArrest, XMLThreatProtection, XMLtoJSON, XSLTransform |
| Deployment errors | AssignMessage, BasicAuthentication, ExtractVariables, InvalidateCache, JavaScript, KeyValueMapOperations, LookupCache, MessageLogging, PopulateCache, PythonScript, Quota, RegularExpressionProtection, ResetQuota, ResponseCache, SAMLAssertion, ServiceCallout, SpikeArrest, StatisticsCollector, XMLtoJSON, XSLTransform |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/introduction (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/policies/introduction (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/network-configuration/connectivity-with-sb-psc-targets (the same error message is shown in the index table).
- The automated issue surfacing playbooks start from the output of `kubectl -n apigee get apigeeissues`.
- Only playbooks for the topics in this category are written out as pages; the other playbooks are listed here only. The index table also lists two rows pointing to the same Istio replica count playbook.
- Distance line: Cloud Logging is covered by `gcp-observability`; Private Service Connect and DNS by `gcp-networking`.

## Related

- [troubleshooting-apigee-hybrid.md](./troubleshooting-apigee-hybrid.md)
- [504-target-read-timeout.md](./504-target-read-timeout.md)
- [target-connect-host-not-reachable.md](./target-connect-host-not-reachable.md)
- [dns-resolution-timeouts.md](./dns-resolution-timeouts.md)
- [api-calls-fail-timeout-errors.md](./api-calls-fail-timeout-errors.md)
- [connectivity-with-sb-psc-targets.md](./connectivity-with-sb-psc-targets.md)
- [no-active-runtime-pods-warning.md](./no-active-runtime-pods-warning.md)
- [ts-message-processor.md](./ts-message-processor.md)
