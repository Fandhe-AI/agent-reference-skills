---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-gpu-inference.html
---

# Run inference workloads on GPU-accelerated functions

## Signature / Usage

This page shows how to run model inference on GPU-accelerated functions with the vLLM or SGLang base image. You first deploy a model with the default handler and invoke it through the server's OpenAI-compatible API. The quickest way to try an image is to point it at a model on a third-party source (such as the Hugging Face Hub). The examples then switch to loading the model from Amazon S3, which is the configuration to use for production functions.

### Prerequisites

Before you begin, make sure that you have the following:
- A GPU capacity provider, an execution role for the function, and Docker and the AWS CLI installed. For instructions on creating a capacity provider, see [Getting started](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-gpu-getting-started.html).
- At least one GPU instance type in your capacity provider that can provide the 12 GB of accelerator memory and 16,384 MB of system memory that the examples request, such as `g4dn.2xlarge` or larger (for example, `g6.2xlarge`).
- The GPU base images, which are published in the Lambda public ECR gallery at `public.ecr.aws/lambda/deep-learning-containers/<framework>:<tag>`, for example `public.ecr.aws/lambda/deep-learning-containers/vllm:cuda`. The examples on this page use the 1.x release of each image, indicated by the `cuda-v1` tag on the image. For the available images and tags, see [GPU base images](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-gpu-base-images.html).
- An Amazon ECR repository in the Region you build in. The examples push the images you build to a repository in `us-east-2`; replace it with the Region you build in.

For more information about GPU-accelerated functions, see [GPU support for Lambda Managed Instances](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-gpu.html) and [GPU base images](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-gpu-base-images.html).

### Serve a model with vLLM or SGLang

Use the vLLM or SGLang base image to serve a model using an OpenAI-compatible API without writing handler code. Each image packages the inference server and a default handler. When an execution environment starts, the image starts the server once during initialization, and every worker process forwards its invocations to that server over local HTTP. One copy of the model serves all concurrent invocations in the execution environment, and the server batches them. The image checks the server's health while the execution environment runs; if the server exits or stops answering, Lambda replaces the execution environment. You set the model with one environment variable and deploy.

#### Choose where the model loads from

The simplest way to use a model is to point `MODEL_ID` at a Hugging Face model ID. The image downloads the model from the Hugging Face Hub to `/tmp` during initialization, which requires outbound internet access from the capacity provider's subnets and enough `EphemeralStorage` for the model:

```dockerfile
FROM public.ecr.aws/lambda/deep-learning-containers/vllm:cuda-v1

ENV MODEL_ID=Qwen/Qwen2.5-1.5B-Instruct
```

If you point `MODEL_ID` at a Hugging Face model ID, we recommend that you also set `HF_TOKEN` to raise your download rate limit and to access private or gated models. `HF_TOKEN` is a secret, so set it as a function environment variable rather than baking it into the image. For production, store it in [AWS Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html) and read it in your initialization code instead of passing it in plaintext.

```bash
aws lambda update-function-configuration \
  --function-name my-gpu-function \
  --environment 'Variables={MODEL_ID=Qwen/Qwen2.5-1.5B-Instruct,HF_TOKEN=<your-hugging-face-token>}'
```

Pointing `MODEL_ID` at a Hugging Face model ID is fine for a first test, but not for a production function. A Hugging Face download crosses the internet, depends on the Hub's speed and your NAT gateway, and repeats on every new execution environment, which slows scale-out. The rest of this page loads the model from an S3 bucket in the same Region as the function instead. Copy the model to your bucket once:

```bash
hf download Qwen/Qwen2.5-1.5B-Instruct --local-dir ./model
aws s3 sync ./model s3://amzn-s3-demo-bucket/models/Qwen2.5-1.5B-Instruct/
```

The function's execution role needs `s3:GetObject` and `s3:ListBucket` on the S3 prefix path, and the capacity provider's VPC needs a route to Amazon S3 through a gateway VPC endpoint or a NAT gateway.

#### Configuring your Dockerfile

```dockerfile
FROM public.ecr.aws/lambda/deep-learning-containers/vllm:cuda-v1
```

The image's entry point starts the Lambda runtime interface client, and its default `CMD` names the image's default handler, so the Dockerfile needs only the `FROM` line. Set `MODEL_ID` and `VLLM_LOAD_FORMAT` as function environment variables ([Step 2](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-gpu-inference.html#lambda-managed-instances-gpu-inference-serve-create-function)) rather than baking them into the image, so you can change them without rebuilding. `VLLM_LOAD_FORMAT=runai_streamer` reads a model in safetensors format tensor by tensor into GPU memory. With a model in Amazon S3, the weights go straight from Amazon S3 into GPU memory, no `/tmp` space is needed for the model, and the write to and read from local storage are skipped, which matters for models of several gigabytes. With a model ID from a third-party source, vLLM downloads the repository to `/tmp` first, whatever the load format, so size `EphemeralStorage` for the model. Leave `VLLM_LOAD_FORMAT` unset for a model that is not in safetensors format; vLLM then downloads it to `/tmp` and loads it from there. In both cases the load happens when you publish the function version, before the version becomes `Active`. To switch models, update `MODEL_ID` in the function's environment variables and publish a new version. No image rebuild is needed.

#### Step 1: Build and push the image

Create your GPU function image as shown below:

Using AWS CLI:

```bash
aws ecr create-repository --repository-name my-gpu-function --region us-east-2

aws ecr get-login-password --region us-east-2 | \
  docker login --username AWS --password-stdin 111122223333.dkr.ecr.us-east-2.amazonaws.com

docker build -t my-gpu-function .
docker tag my-gpu-function:latest 111122223333.dkr.ecr.us-east-2.amazonaws.com/my-gpu-function:v1
docker push 111122223333.dkr.ecr.us-east-2.amazonaws.com/my-gpu-function:v1
```

#### Step 2: Create the function

Create a function on your GPU capacity provider from the image you pushed to Amazon ECR. Set `AcceleratorMemorySize` to 12 GB in `AcceleratorConfig`, `MemorySize` to 16,384 MB, and `ExecutionEnvironmentMemoryGiBPerVCpu` to 4, and leave `PerExecutionEnvironmentMaxConcurrency` at its default. 12 GB of accelerator memory holds the 1.5-billion-parameter model, about 3 GB in 16-bit precision, and leaves room for the key-value cache that vLLM sizes from the memory it is allowed to use (`VLLM_GPU_MEM_UTIL`, 80 percent by default) to serve concurrent requests. The default concurrency of 4 sends four requests at a time to the one server process, which fits them in that cache. 16,384 MB of memory covers the server process, the CUDA libraries, and the weights while they pass through CPU memory during loading. The vLLM server handles concurrent requests itself, so the default concurrency is appropriate. The ratio matters because the execution environment's vCPUs are carved out of the instance: 16,384 MB at the default ratio of 2 GiB per vCPU asks for 8 vCPUs, which is every vCPU on a `g6.2xlarge`. The version fails to activate with `IncompatibleAcceleratorInstanceTypes`. At 4 GiB per vCPU the same memory needs 4 vCPUs and fits.

Using AWS CLI:

```bash
aws lambda create-function \
  --function-name my-gpu-function \
  --package-type Image \
  --code ImageUri=111122223333.dkr.ecr.us-east-2.amazonaws.com/my-gpu-function:v1 \
  --role arn:aws:iam::111122223333:role/my-gpu-function-role \
  --memory-size 16384 \
  --timeout 900 \
  --environment 'Variables={MODEL_ID=s3://amzn-s3-demo-bucket/models/Qwen2.5-1.5B-Instruct/,VLLM_LOAD_FORMAT=runai_streamer}' \
  --accelerator-config '{"AcceleratorMemorySize":12}' \
  --capacity-provider-config '{"LambdaManagedInstancesCapacityProviderConfig":{"CapacityProviderArn":"arn:aws:lambda:us-east-2:111122223333:capacity-provider:my-gpu-capacity-provider","ExecutionEnvironmentMemoryGiBPerVCpu":4}}'
```

#### Step 3: Publish the function and invoke the function

Publish the function to `$LATEST.PUBLISHED`. Publishing runs the initialization code: Lambda pulls the image, the image starts the vLLM server, and the server loads the model. The version becomes `Active` when the server is ready. Loading the model from Amazon S3 is faster than downloading it from a third-party source during initialization.

Using AWS CLI:

```bash
aws lambda publish-version --function-name my-gpu-function --publish-to LATEST_PUBLISHED

aws lambda get-function-configuration \
  --function-name my-gpu-function \
  --qualifier '$LATEST.PUBLISHED' \
  --query State
```

When the state is `Active`, invoke the function. The unqualified function name invokes `$LATEST.PUBLISHED`. The event is an OpenAI chat completion request. The handler forwards a request that contains `messages` to the server's `/v1/chat/completions` endpoint, and a request that contains `prompt` to `/v1/completions`.

```bash
aws lambda invoke \
  --function-name my-gpu-function \
  --cli-binary-format raw-in-base64-out \
  --payload '{"messages":[{"role":"user","content":"Explain what a GPU does in one sentence."}],"max_tokens":64}' \
  response.json

cat response.json
```

The response is the server's OpenAI-compatible response. Its `model` field is the value of `MODEL_ID`, here the `s3://` prefix. To return a stable model name instead, set the `SERVED_MODEL_NAME` environment variable; the handler then uses it as the default and the server reports it.

```json
{
  "id": "chatcmpl-...",
  "model": "s3://amzn-s3-demo-bucket/models/Qwen2.5-1.5B-Instruct/",
  "choices": [
    {
      "message": {"role": "assistant", "content": "A GPU performs many simple calculations in parallel, ..."},
      "finish_reason": "stop"
    }
  ],
  "usage": {"prompt_tokens": 17, "completion_tokens": 24, "total_tokens": 41}
}
```

If your request includes tools, the server needs a tool call parser to choose a tool itself. Set `VLLM_SERVER_ARGS` to `--enable-auto-tool-choice --tool-call-parser <parser>` with the parser for your model, and the server accepts `tool_choice` set to `auto` or omitted. Without these flags, set `tool_choice` to `required` or to the name of a tool; requests with `auto` or no `tool_choice` fail.

### Configuration

The images expose the server's settings as environment variables prefixed with `VLLM_` for vLLM and `SGLANG_` for SGLang, for example `VLLM_GPU_MEM_UTIL` and `VLLM_MAX_MODEL_LEN`, or `SGLANG_MEM_FRACTION` and `SGLANG_MAX_TOTAL_TOKENS`. The following table lists common variables. For the full list and their defaults, see the vLLM and SGLang sections of [GPU base images](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-gpu-base-images.html). For the models tested with each image, see the [vLLM supported models](https://aws.github.io/deep-learning-containers/vllm/models/) and [SGLang supported models](https://aws.github.io/deep-learning-containers/sglang/models/) lists on the GitHub website. Other models supported by vLLM or SGLang, including embedding, audio-language, and vision-language models, should also work.

| Variable | Default | Description | 
| --- | --- | --- | 
| MODEL\_ID | Qwen/Qwen2.5-0.5B-Instruct | Hugging Face model ID, S3 prefix, or local path | 
| SERVED\_MODEL\_NAME | Not set | Stable model name clients use in the response's model field; passed to the server as --served-model-name. Defaults to MODEL\_ID. | 
| VLLM\_LOAD\_FORMAT | Not set | Set to runai\_streamer to stream weights from Amazon S3 into memory | 
| VLLM\_GPU\_MEM\_UTIL | 0.8 | vLLM --gpu-memory-utilization | 
| VLLM\_MAX\_MODEL\_LEN | Not set | vLLM --max-model-len | 
| VLLM\_SERVER\_PORT | 8000 | Local port the vLLM server listens on | 
| VLLM\_SERVER\_TIMEOUT | 600 | Seconds to wait for the server to become ready | 
| VLLM\_SERVER\_ARGS | Not set | Additional vllm serve flags, for example --enable-auto-tool-choice --tool-call-parser hermes | 
| SGLANG\_MEM\_FRACTION | 0.8 | SGLang --mem-fraction-static | 
| SGLANG\_ATTENTION\_BACKEND | flashinfer | SGLang --attention-backend | 
| SGLANG\_MAX\_TOTAL\_TOKENS | Not set | SGLang --max-total-tokens | 
| SGLANG\_SERVER\_TIMEOUT | 600 | Seconds to wait for the server to become ready | 
| SGLANG\_SERVER\_ARGS | Not set | Additional sglang.launch\_server flags, for example --tool-call-parser qwen | 
| ENGINE\_EXTENSION | on | Set to off to keep the image from starting the server, for a handler that starts its own | 
| ENGINE\_HEALTH\_INTERVAL | 10 | Seconds between health checks of the running server | 
| ENGINE\_HEALTH\_TIMEOUT | 10 (vLLM), 30 (SGLang) | Seconds to wait for each health check | 
| ENGINE\_HEALTH\_FAILURES | 3 | Consecutive failed health checks before Lambda replaces the execution environment | 

### Clean up

Delete the function, then delete the capacity provider if you no longer need it.

Using AWS CLI:

```bash
aws lambda delete-function --function-name my-gpu-function
aws lambda delete-capacity-provider --capacity-provider-name my-gpu-capacity-provider
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-gpu-inference.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-gpu-inference.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Omitted: the "Customize request handling with your own handler" section (Sample Dockerfile, Sample Handlers and Steps 4 and 5) and the last sentence of the introduction, which announces that section, because a review raised as P0 that the sample handler's `requests` timeout does not keep the request within the invocation deadline, and that Step 5 runs `publish-version` right after `update-function-code`; https://docs.aws.amazon.com/lambda/latest/dg/functions-states.html (retrieved 2026-12-02) states that `PublishVersion` fails while `LastUpdateStatus` is `InProgress`. Fixing either would need code or steps that are not in the source.
- Caution: Step 3 runs `publish-version` after the function is created in Step 2. https://docs.aws.amazon.com/lambda/latest/dg/functions-states.html (retrieved 2026-12-02) states that "The following operations fail while function creation is pending" and that, while an update is in progress (`"LastUpdateStatus": "InProgress"`), "The following operations fail", listing [PublishVersion](https://docs.aws.amazon.com/lambda/latest/api/API_PublishVersion.html) in both lists. The function must reach the `Active` state (after an update, `LastUpdateStatus` `Successful`) before you run `publish-version`.
- Cleanup: these commands delete resources (`--function-name` / `--capacity-provider-name` / resource IDs scope each deletion); run them only against the resources created in this walkthrough.
- Distinct from: Docker itself (Dockerfile, Buildx) is covered by the `docker` skill; this page covers only Lambda container images built from AWS base images.

## Related

- [README](./README.md)
- [Lambda Managed Instances](./lambda-managed-instances.md)
- [Optimizing startup time for GPU-accelerated functions](./lambda-managed-instances-gpu-startup.md)
- [Run media and graphics workloads on GPU-accelerated functions](./lambda-managed-instances-gpu-media.md)
