---
source: https://docs.aws.amazon.com/lambda/latest/dg/governance-code-scanning.html
---

# Automate security assessments for Lambda with Amazon Inspector

## Signature / Usage

 [Amazon Inspector](https://aws.amazon.com/inspector/) is a vulnerability management service that continually scans workloads for known software vulnerabilities and unintended network exposure. Amazon Inspector creates a finding that describes the vulnerability, identifies the affected resource, rates the severity of the vulnerability, and provides remediation guidance.

Amazon Inspector support provides continuous, automated security vulnerability assessments for Lambda functions and layers. Amazon Inspector provides two scan types for Lambda:
- **Lambda standard scanning (default):** Scans application dependencies within a Lambda function and its layers for [package vulnerabilities](https://docs.aws.amazon.com/inspector/latest/user/findings-types.html#findings-types-package).
- **Lambda code scanning**: Scans the custom application code in your functions and layers for [code vulnerabilities](https://docs.aws.amazon.com/inspector/latest/user/findings-types.html#findings-types-code). You can either activate Lambda standard scanning or activate Lambda standard scanning together with Lambda code scanning.

To enable Amazon Inspector, navigate to the [Amazon Inspector console](https://console.aws.amazon.com/inspector/), expand the **Settings** section, and choose **Account Management**. On the **Accounts** tab, choose **Activate**, and then select one of the scan options.

You can enable Amazon Inspector for multiple accounts and delegate permissions to manage Amazon Inspector for the organization to specific accounts while setting up Amazon Inspector. While enabling, you need to grant Amazon Inspector permissions by creating the role: `AWSServiceRoleForAmazonInspector2`. In the Amazon Inspector console, you can create this role using a one-step option.

For Lambda standard scanning, Amazon Inspector initiates vulnerability scans of Lambda functions in the following situations:
- As soon as Amazon Inspector discovers an existing Lambda function.
- When you deploy a new Lambda function.
- When you deploy an update to the application code or dependencies of an existing Lambda function or its layers.
- Whenever Amazon Inspector adds a new common vulnerabilities and exposures (CVE) item to its database, and that CVE is relevant to your function.

For Lambda code scanning, Amazon Inspector evaluates your Lambda function application code using automated reasoning and machine learning that analyzes your application code for overall security compliance. If Amazon Inspector detects a vulnerability in your Lambda function application code, Amazon Inspector produces a detailed **Code Vulnerability** finding. For a list of possible detections, see the [Amazon CodeGuru Detector Library](https://docs.aws.amazon.com/codeguru/detector-library/).

To view the findings, go to the [Amazon Inspector console](https://console.aws.amazon.com/inspector/). On the **Findings** menu, choose **By Lambda function** to display the security scan results that were performed on Lambda functions.

To exclude a Lambda function from standard scanning, tag the function with the following key-value pair:
- `Key:InspectorExclusion`
- `Value:LambdaStandardScanning`

To exclude a Lambda function from code scans, tag the function with the following key-value pair:
- `Key:InspectorCodeExclusion`
- `Value:LambdaCodeScanning`

For example, as shown in following image, Amazon Inspector automatically detects vulnerabilities and categorizes the findings of type **Code Vulnerability**, which indicates that the vulnerability is in the code of the function, and not in one of the code-dependent libraries. You can check these details for a specific function or multiple functions at once.

You can dive further into each of these findings and learn how to remediate the issue.

While working with your Lambda functions, ensure that you comply with the naming conventions for your Lambda functions. For more information, see [Working with Lambda environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html).

You are responsible for the remediation suggestions that you accept. Always review remediation suggestions before accepting them. You might need to make edits to remediation suggestions to ensure that your code does what you intended.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/configuration-tags.html

```
aws lambda tag-resource \
--resource arn:aws:lambda:{{us-east-2:123456789012:resource-type:my-resource}} \
--tags {{Department}}={{Marketing}},{{CostCenter}}={{1234ABCD}}
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/governance-code-scanning.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/governance-code-scanning.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/configuration-tags.html (retrieved 2026-12-02): the `aws lambda tag-resource` command; the page excludes a function from Amazon Inspector scanning by tagging the function.
- Omitted: 2 image(s) (figures and screenshots); sentences that refer to them are kept, and the figures are not reproduced.
- Corrected from the official docs: the source says "`Value:``LambdaCodeScanning`"; https://docs.aws.amazon.com/inspector/latest/user/scanning_resources_lambda_code_exclude_functions.html (retrieved 2026-12-08) gives the tag key `InspectorCodeExclusion` with the value `LambdaCodeScanning`.

## Related

- [security-governance-and-compliance](./README.md)
- [governance-code-signing](./governance-code-signing.md)
- [governance-observability](./governance-observability.md)
