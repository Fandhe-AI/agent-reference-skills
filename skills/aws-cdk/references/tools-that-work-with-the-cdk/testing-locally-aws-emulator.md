---
source: https://docs.aws.amazon.com/cdk/v2/guide/testing-locally-aws-emulator.html
---

# Locally deploy and test AWS CDK applications with the AWS Emulator

## Signature / Usage

The [AWS Emulator](https://docs.aws.amazon.com/emulator/latest/userguide/what-is-service.html) emulates AWS service APIs locally, so you can deploy applications defined with the AWS Cloud Development Kit (AWS CDK) without an AWS account. Use it for building and testing, not for production or security testing.

### Deploy a CDK application to the AWS Emulator

To deploy a CDK application to the AWS Emulator, complete the following steps:

1. Start the emulator. For instructions on starting the emulator, see [Getting started](https://docs.aws.amazon.com/emulator/latest/userguide/getting-started.html) in the *AWS Emulator User Guide*. On macOS and Windows, see [Getting started with Docker](https://docs.aws.amazon.com/emulator/latest/userguide/getting-started-docker.html).

1. Set the environment variables described in [Pointing your AWS SDK at AWS Emulator](https://docs.aws.amazon.com/emulator/latest/userguide/point-sdk-to-emulator.html). The CDK CLI reads the same variables as the AWS SDKs, including `AWS_ENDPOINT_URL`. The CLI trusts the emulator’s certificate through `AWS_CA_BUNDLE` or the `ca_bundle` setting of the active profile. You can also pass the `--ca-bundle-path` option.

1. Bootstrap the emulator. Its account is always `000000000000`:

   ```bash
   $ cdk bootstrap aws://000000000000/us-east-1
   ```

1. Deploy your app:

   ```bash
   $ cdk deploy
   ```

When the deployment finishes, the CDK CLI prints the stack ARN, which contains the emulator’s account ID, `000000000000`.

The emulator keeps its state in memory only, so you must bootstrap it again every time it starts.

### Check whether your resources are supported

To check whether the resources in your app are supported, see [Checking whether your project works with AWS Emulator](https://docs.aws.amazon.com/emulator/latest/userguide/check-project.html) in the *AWS Emulator User Guide*.

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/testing-locally-aws-emulator.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/testing-locally-aws-emulator.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
<!-- markdownlint-disable MD037 -->
- Corrected from the official docs: the source says "in the * AWS Emulator User Guide*"; the spaces just inside the emphasis markers were removed (MD037).
<!-- markdownlint-enable MD037 -->
- `000000000000` is the emulator's fixed account ID, as published; it is not a real AWS account. The `cdk bootstrap` and `cdk deploy` commands here target the emulator only when the endpoint environment variables from step 2 are set; without them they target your real AWS account.
- Running the emulator in Docker is described in the linked AWS Emulator guide; container tooling is covered by `docker`. AWS Lambda is an AWS service (not Cloudflare Workers, Vercel or Cloud Run functions).

## Related

- [tools-that-work-with-the-cdk](./README.md)
- [Getting started with locally testing](./testing-locally-getting-started.md)
- [Local testing AWS CDK applications with AWS SAM](./testing-locally-with-sam-cli.md)
