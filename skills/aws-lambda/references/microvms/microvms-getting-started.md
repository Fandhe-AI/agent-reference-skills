---
source: https://docs.aws.amazon.com/lambda/latest/dg/microvms-getting-started.html
---

# Create your first Lambda MicroVM

## Signature / Usage

This tutorial walks you through creating a AWS Lambda MicroVM image and running a MicroVM from it. By the end, you'll have a running application accessible over HTTPS.

### Prerequisites

You need two things before you start:

1. **An Amazon S3 bucket** in your preferred AWS Region to store your application artifact (the zip file you'll create in Step 2).

1. **An IAM build role** that Lambda assumes during image creation. Lambda uses this role to download your code artifact from Amazon S3 and write build logs to CloudWatch.

Create the IAM role with the following trust policy. This allows the Lambda service to assume the role:

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Principal": { "Service": "lambda.amazonaws.com" },
    "Action": "sts:AssumeRole"
  }]
}
```

Attach the following permissions policy to the role. Replace `<your-bucket-name>` with your Amazon S3 bucket name:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": ["s3:GetObject"],
      "Resource": "arn:aws:s3:::<your-bucket-name>/*"
    },
    {
      "Effect": "Allow",
      "Action": ["logs:CreateLogGroup", "logs:CreateLogStream", "logs:PutLogEvents"],
      "Resource": "arn:aws:logs:*:*:*"
    }
  ]
}
```

> [!NOTE]
> If your `Dockerfile` pulls from a private AWS ECR repository, also add `ecr:GetAuthorizationToken`, `ecr:BatchGetImage`, `ecr:BatchCheckLayerAvailability`, and `ecr:GetDownloadUrlForLayer` to the permissions policy.

### Creating your first MicroVM image

A MicroVM image captures your application in a fully initialized state. When you run a MicroVM from this image, your application starts immediately – no boot or initialization delay.

#### Step 1: Write your application and Dockerfile

Create a simple HTTP server that runs inside your MicroVM. This example uses Node.js with no external dependencies:

**`app.js`**

```javascript
// Minimal HTTP server — listens on port 8080
const http = require('http');

const server = http.createServer((req, res) => {
  res.writeHead(200, { 'Content-Type': 'application/json' });
  res.end(JSON.stringify({ status: 'ok', path: req.url }));
});

server.listen(8080, () => {
  console.log('Listening on port 8080');
});
```

Next, create a `Dockerfile` that packages and starts your application:

**`Dockerfile`**

```dockerfile
# Use a lightweight Node.js runtime for your application layers
FROM node:24-alpine

# Set the working directory inside the container
WORKDIR /app

# Copy your application code
COPY app.js .

# Declare the port your app listens on
EXPOSE 8080

# Start the application — Lambda snapshots the running state
CMD ["node", "app.js"]
```

> [!NOTE]
> The `FROM` instruction sets the container image for your application layers. You can use any compatible container image. The Lambda managed base image (which provides the MicroVM operating system and service components) is specified separately with `--base-image-arn` in Step 3.
> If your application generates unique values (IDs, secrets, or cryptographic material), use your language's standard cryptographically secure pseudorandom number generator (CSPRNG) library to ensure uniqueness across MicroVMs. If your application uses OpenSSL, use the Lambda base container image which includes a snapshot-compatible version. For details, see the snapshot compatibility section in [MicroVM Images](https://docs.aws.amazon.com/lambda/latest/dg/microvms-images.html).

#### Step 2: Package and upload to Amazon S3

Package your `app.js` and `Dockerfile` into a zip archive, then upload it to your Amazon S3 bucket. Run the following commands in your terminal:

```bash
zip app.zip app.js Dockerfile
aws s3 cp app.zip s3://{{your-bucket-name}}/app.zip
```

#### Step 3: Create the MicroVM image

Call `create-microvm-image` to start the build. Lambda downloads your zip from Amazon S3, runs your `Dockerfile`, starts your application, and captures a Firecracker snapshot of the fully initialized state:

```bash
aws lambda-microvms create-microvm-image \
  --name my-first-microvm-image \
  --code-artifact uri=s3://{{your-bucket-name}}/app.zip \
  --base-image-arn arn:aws:lambda:{{us-east-1}}:aws:microvm-image:al2023-1 \
  --build-role-arn arn:aws:iam::{{123456789012}}:role/MicrovmBuildRole
```

**Default CPU architecture**  
This command builds the image for the default `ARM64` CPU architecture. To build for `x86_64` instead, add `--cpu-configurations architecture=X86_64`. For more information, see [CPU architecture](https://docs.aws.amazon.com/lambda/latest/dg/microvms-images.html#microvms-images-cpu-architecture).

The image starts in `CREATING` state. Check the build status with:

```bash
aws lambda-microvms get-microvm-image \
  --image-identifier my-first-microvm-image
```

When the build completes, the `state` field changes to `CREATED`:

Adapted (not in the official docs): the field names `imageName` and `imageVersion` were changed to `name` and `latestActiveImageVersion`, the names in the `GetMicrovmImage` response.

```json
{
  "name": "my-first-microvm-image",
  "imageArn": "arn:aws:lambda:{{us-east-1}}:123456789012:microvm-image:my-first-microvm-image",
  "state": "CREATED",
  "latestActiveImageVersion": "1.0",
  ...
}
```

If the state is `CREATE_FAILED`, check the build logs in CloudWatch under `/aws/lambda-microvms/my-first-microvm-image`.

### Running your first MicroVM

Once your MicroVM image reaches `CREATED` state, you can run MicroVMs from it. Each image can launch many MicroVMs – one per tenant, user session, or job.

Run a MicroVM with the following command:

```bash
aws lambda-microvms run-microvm \
  --image-identifier my-first-microvm-image \
  --ingress-network-connectors "arn:aws:lambda:{{us-east-1}}:aws:network-connector:aws-network-connector:HTTP_INGRESS" \
  --egress-network-connectors "arn:aws:lambda:{{us-east-1}}:aws:network-connector:aws-network-connector:INTERNET_EGRESS" \
  --idle-policy '{"autoResumeEnabled":true,"maxIdleDurationSeconds":900,"suspendedDurationSeconds":300}'
```

Parameters explained:
- `--ingress-network-connectors` – Enables inbound HTTPS traffic to your MicroVM on all ports. This is a Lambda-managed connector.
- `--egress-network-connectors` – Enables outbound internet access from your MicroVM. This is a Lambda-managed connector.
- `--idle-policy` – Configures automatic suspend-resume behavior. This policy suspends the MicroVM after 15 minutes of inactivity, keeps it suspended for up to 5 minutes, and resumes automatically when traffic arrives.

The response includes the MicroVM ID and endpoint URL:

```json
{
  "microvmId": "mvm-01234567-abcd-ef01-2345-6789abcdef01",
  "state": "PENDING",
  "endpoint": "mvm-01234567-abcd-ef01-2345-6789abcdef01.lambda-microvm.{{us-east-1}}.on.aws",
  ...
}
```

Wait for the state to reach `RUNNING`:

```bash
aws lambda-microvms get-microvm \
  --microvm-identifier mvm-01234567-abcd-ef01-2345-6789abcdef01
```

### Connecting to your MicroVM

All requests to a MicroVM endpoint require an authentication token. Generate one with:

```bash
aws lambda-microvms create-microvm-auth-token \
  --microvm-identifier mvm-01234567-abcd-ef01-2345-6789abcdef01 \
  --expiration-in-minutes 30 \
  --allowed-ports '[{"allPorts":{}}]'
```

The response includes the token at the key `X-aws-proxy-auth` of the `authToken` map. Use it to send a request to your running application:

```bash
curl https://mvm-01234567-abcd-ef01-2345-6789abcdef01.lambda-microvm.{{us-east-1}}.on.aws/ \
  -H "X-aws-proxy-auth: {{token-value}}"
```

You should see the response from your application:

```json
{"status":"ok","path":"/"}
```

Your MicroVM is running and serving traffic. The application you wrote in Step 1 is live at the endpoint URL.

### Clean up

To avoid ongoing charges, terminate the MicroVM when you're done:

```bash
aws lambda-microvms terminate-microvm \
  --microvm-identifier mvm-01234567-abcd-ef01-2345-6789abcdef01
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/microvms-getting-started.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/microvms-getting-started.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- `terminate-microvm` ends the MicroVM permanently and stops all charges; the tutorial's last step runs it against the example MicroVM ID.
- The `Dockerfile` in this tutorial is built by Lambda from the managed MicroVM base image; for Dockerfile syntax in general, see `docker`.
- The tutorial's bucket and role policies use placeholders such as `<your-bucket-name>`; replace them with your own values and keep the build role limited to the bucket you use.
- Corrected from the official docs: the source says "`ecr:GetAuthorizationToken` and `ecr:BatchGetImage`"; the build role policy for a private ECR image on https://docs.aws.amazon.com/lambda/latest/dg/microvms-images.html (retrieved 2026-12-02) lists `ecr:GetAuthorizationToken`, `ecr:BatchCheckLayerAvailability`, `ecr:GetDownloadUrlForLayer`, and `ecr:BatchGetImage`.
- Adapted (not in the official docs): the `get-microvm-image` response example uses the field names `imageName` and `imageVersion`; the `GetMicrovmImage` output in the Lambda MicroVMs API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lambda-microvms/service/2025-09-09/lambda-microvms-2025-09-09.json, retrieved 2026-12-08) has `name` and `latestActiveImageVersion` instead.
- Corrected from the official docs: the source says "a token in the `authToken` field"; the `CreateMicrovmAuthToken` response in the Lambda MicroVMs API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lambda-microvms/service/2025-09-09/lambda-microvms-2025-09-09.json, retrieved 2026-12-08) defines `authToken` as a map and says to use the value at the key "X-aws-proxy-auth" as the header value.

## Related

- [microvms](./README.md)
- [AWS Lambda MicroVMs core concepts](./microvms-how-it-works.md)
- [MicroVM images](./microvms-images.md)
- [Running and using MicroVMs](./microvms-launching.md)
- [Using Lambda MicroVMs as a sandbox for Claude Managed Agents](./microvms-integrations-claude-managed-agents.md)
