---
source: https://docs.aws.amazon.com/amplify/latest/userguide/WAF-integration.html
---

# Firewall

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

The Amplify managed firewall protects every Amplify app. It uses AWS WAF (AWS Web Application Firewall), a managed cloud web application firewall service, with a set of AWS recommended protections that do the following:
- Block IP addresses of potential threats, based on Amazon internal threat intelligence.
- Protect against the most common vulnerabilities in web applications, as described in the [OWASP Top 10](https://owasp.org/www-project-top-ten/).
- Defend against malicious actors who try to discover application vulnerabilities.

Every app also has built-in distributed denial of service (DDoS) protection. Both are included at no additional cost, and you do not need to configure anything. Use the default rules unless you need rules that the Amplify managed firewall does not provide.

### Amplify managed firewall

By default, the Amplify managed firewall protects your app. Requests that do not match a blocking rule reach your app. You do not need to do anything. Amplify applies these rules automatically when you create an app. The Amplify managed firewall includes the following rules.

| Rule | Description | 
| --- | --- | 
| Known bad inputs | Blocks request patterns associated with exploitation or discovery of vulnerabilities, using the AWS Managed Rules group `AWSManagedRulesKnownBadInputsRuleSet`. See [Known bad inputs managed rule group](https://docs.aws.amazon.com/waf/latest/developerguide/aws-managed-rule-groups-baseline.html#aws-managed-rule-groups-baseline-known-bad-inputs) in the *AWS WAF Developer Guide*. | 
| Amazon IP reputation list | Blocks requests from IP addresses that Amazon threat intelligence identifies as malicious, using the AWS Managed Rules group `AWSManagedRulesAmazonIpReputationList`. See [Amazon IP reputation list managed rule group](https://docs.aws.amazon.com/waf/latest/developerguide/aws-managed-rule-groups-ip-rep.html#aws-managed-rule-groups-ip-rep-amazon) in the *AWS WAF Developer Guide*. | 
| Core rule set (CRS) | Blocks common web exploits, such as cross-site scripting and file inclusion, using the AWS Managed Rules group `AWSManagedRulesCommonRuleSet`. See [Core rule set (CRS) managed rule group](https://docs.aws.amazon.com/waf/latest/developerguide/aws-managed-rule-groups-baseline.html#aws-managed-rule-groups-baseline-crs) in the *AWS WAF Developer Guide*. | 

Many tools send requests without a `User-Agent` header by default. If you call your app from a script or a server, set a `User-Agent` header.

The same firewall protects your frontend and your backend.

Snippet taken from https://docs.aws.amazon.com/amplify/latest/userguide/customize-your-app-firewall-monitor.html

```bash
aws amplifygen3 logs get --log-type firewall -e production --since 24h --filter '{ $.surface = "backend" }'
```

To keep credentials private, the Amplify managed firewall hashes the `authorization`, `cookie`, `x-api-key`, `apikey`, and `x-amplifygen3-session` request headers in firewall logs and sampled requests. It also replaces the query string, which can contain tokens and signed URL signatures. The raw values never appear. Your app still receives the original request.

#### Request body inspection

At no additional cost, the Amplify managed firewall inspects the request headers and the request body. For the body, it uses the AWS WAF default inspection limit for CloudFront, 16 KB, which covers typical form submissions and API calls. For more information about this limit and how AWS WAF handles larger request bodies, see [Oversize web request components in AWS WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-oversize-request-components.html) in the *AWS WAF Developer Guide*.

For large uploads, such as images, videos, and documents, upload files directly to Amazon S3 with a presigned URL instead of sending them through your app. Your app creates the presigned URL, and the client uploads the file to Amazon S3. For instructions on creating presigned URLs, see [Uploading objects with presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/PresignedUrlUploadObject.html) in the *Amazon S3 User Guide*.

### DDoS protection

AWS Shield Standard is automatically enabled at no extra charge for your AWS Amplify app, guarding against common volumetric and protocol attacks (such as UDP reflection and TCP SYN floods) at the network and transport layers (layer 3 and 4). This protection is always on and requires no configuration. All incoming packets to your app are inspected by a fully inline DDoS mitigation system, and traffic is never rerouted to a scrub center or external proxy network to be evaluated. As a result, AWS Shield adds no observable latency to your app’s traffic.

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/WAF-integration.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/WAF-integration.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Snippet taken from https://docs.aws.amazon.com/amplify/latest/userguide/customize-your-app-firewall-monitor.html (retrieved 2026-12-24): the source page has no code, so the `logs get --log-type firewall` command, which reads backend requests from the firewall logs is borrowed.
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; the wording is unchanged.

## Related

- [README](./README.md)
- [Add a custom firewall to your app](./customize-your-app-firewall-custom.md)
- [Security in Amplify](./security.md)
