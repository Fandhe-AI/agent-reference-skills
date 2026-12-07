---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-gpu-media.html
---

# Run media and graphics workloads on GPU-accelerated functions

## Signature / Usage

The GPUs in the instance families supported by Lambda Managed Instances include hardware video encode and decode engines (NVENC and NVDEC) and support OpenGL and Vulkan rendering. These engines are separate from the CUDA cores, so a transcoding or rendering function uses the GPU without any CUDA code. This page shows a video transcoding function that uses the hardware encoder and decoder, and a rendering function that uses OpenGL without a display. Each example assumes you already have a GPU capacity provider. The resources you create in these examples might result in charges to your AWS account. For more information about GPU support and base images, see [GPU support for Lambda Managed Instances](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-gpu.html) and [GPU base images](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-gpu-base-images.html).

A codec is the format in which a video stream is compressed, such as H.264, HEVC, or AV1. NVDEC decodes compressed video into frames and NVENC encodes frames into compressed video. The codecs each engine handles depend on the GPU generation:

| GPU (instance families) | Decode | Encode | 
| --- | --- | --- | 
| T4 (G4dn) | H.264, HEVC | H.264, HEVC | 
| A10G (G5) | H.264, HEVC, AV1 | H.264, HEVC | 
| L4 (G6, Gr6, G6f, Gr6f) | H.264, HEVC, AV1 | H.264, HEVC, AV1 | 
| L40S (G6e) | H.264, HEVC, AV1 | H.264, HEVC, AV1 | 

For the full list, including VP9 and older codecs, see the [NVIDIA video encode and decode GPU support matrix](https://developer.nvidia.com/video-encode-decode-support-matrix) on the NVIDIA website.

The GPU base images are published in the Lambda public ECR gallery at `public.ecr.aws/lambda/deep-learning-containers/<framework>:<tag>`, for example `public.ecr.aws/lambda/deep-learning-containers/pytorch:cuda-v1`. The examples on this page pin the `cuda-v1` tag of the PyTorch and base images, which tracks the latest 1.x release of each image. For the available images and tags, see [GPU base images](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-gpu-base-images.html). The examples push the images you build to your own Amazon ECR repository in us-east-2. Replace it with the Region you build in.

Use non-fractional GPU instance types for media and rendering functions. On fractional GPU instance types (G6f and Gr6f), the encoder, decoder, and graphics engines are shared with the other instances on the same physical GPU, so the throughput of your function varies with their load. On the other supported instance families, each execution environment has the whole GPU and its engines to itself. Both examples request 16 GB of accelerator memory, which places them on a whole GPU.

### Example 2: Render an image with OpenGL without a display

In this example, you build a function that renders a frame with OpenGL on the GPU and writes it to Amazon S3 as a PNG. The function has no display attached, so it creates its OpenGL context through EGL directly on the GPU device. The same approach applies to any renderer or game engine that can target EGL, and to Vulkan applications, which need no display server either. The function writes to an Amazon S3 bucket in the same Region, so its execution role needs `s3:PutObject` permission on the bucket. The capacity provider's subnets need a route to Amazon S3 through a gateway endpoint or a NAT gateway.

#### Step 1: Build and push the image

Create a directory with the following two files. The image starts from the base image, which contains the Lambda runtime and CUDA libraries but no ML framework. It adds the OpenGL dispatch library and the Python bindings.

Dockerfile:

```dockerfile
FROM public.ecr.aws/lambda/deep-learning-containers/base:cuda-v1

RUN dnf install -y libglvnd-egl libglvnd-opengl libX11 && dnf clean all
RUN pip install --no-cache-dir PyOpenGL numpy pillow boto3

# PyOpenGL defaults to the GLX platform on Linux. Select EGL so that it resolves
# EGL entry points through eglGetProcAddress and needs no X server.
ENV PYOPENGL_PLATFORM=egl

COPY handler.py /var/task/
CMD ["handler.handler"]
```

handler.py:

```python
import io
import os

import boto3
import numpy as np
from OpenGL import EGL, GL
from OpenGL.EGL.EXT.device_base import eglQueryDevicesEXT
from OpenGL.EGL.EXT.platform_base import eglGetPlatformDisplayEXT
from OpenGL.EGL.EXT.platform_device import EGL_PLATFORM_DEVICE_EXT
from OpenGL.raw.EGL._types import EGLDeviceEXT
from PIL import Image

WIDTH, HEIGHT = 1024, 1024
s3 = boto3.client("s3")
_context_pid = None

def create_context():
    # Enumerate GPUs as EGL devices and open the first one, without a display server.
    devices = (EGLDeviceEXT * 8)()
    num_devices = EGL.EGLint()
    eglQueryDevicesEXT(8, devices, num_devices)
    if num_devices.value == 0:
        raise RuntimeError("No EGL devices found")
    display = eglGetPlatformDisplayEXT(EGL_PLATFORM_DEVICE_EXT, devices[0], None)
    if not EGL.eglInitialize(display, None, None):
        raise RuntimeError(f"eglInitialize failed: {hex(EGL.eglGetError())}")

    config_attribs = np.array([
        EGL.EGL_SURFACE_TYPE, EGL.EGL_PBUFFER_BIT,
        EGL.EGL_RENDERABLE_TYPE, EGL.EGL_OPENGL_BIT,
        EGL.EGL_RED_SIZE, 8, EGL.EGL_GREEN_SIZE, 8, EGL.EGL_BLUE_SIZE, 8,
        EGL.EGL_NONE,
    ], dtype=np.int32)
    configs = (EGL.EGLConfig * 1)()
    num_configs = EGL.EGLint()
    EGL.eglChooseConfig(display, config_attribs, configs, 1, num_configs)
    if num_configs.value == 0:
        raise RuntimeError("No matching EGL config")

    surface_attribs = np.array([EGL.EGL_WIDTH, WIDTH, EGL.EGL_HEIGHT, HEIGHT, EGL.EGL_NONE], dtype=np.int32)
    surface = EGL.eglCreatePbufferSurface(display, configs[0], surface_attribs)
    EGL.eglBindAPI(EGL.EGL_OPENGL_API)
    context = EGL.eglCreateContext(display, configs[0], EGL.EGL_NO_CONTEXT, None)
    if not EGL.eglMakeCurrent(display, surface, surface, context):
        raise RuntimeError(f"eglMakeCurrent failed: {hex(EGL.eglGetError())}")


def ensure_context():
    # An EGL context belongs to the process that created it. Create one in each
    # worker process on its first invocation and reuse it afterwards.
    global _context_pid
    if _context_pid != os.getpid():
        create_context()
        _context_pid = os.getpid()


def handler(event, context):
    ensure_context()

    # Draw a color gradient triangle.
    GL.glViewport(0, 0, WIDTH, HEIGHT)
    GL.glClearColor(0.1, 0.1, 0.1, 1.0)
    GL.glClear(GL.GL_COLOR_BUFFER_BIT)
    GL.glBegin(GL.GL_TRIANGLES)
    GL.glColor3f(1.0, 0.0, 0.0); GL.glVertex2f(-0.8, -0.8)
    GL.glColor3f(0.0, 1.0, 0.0); GL.glVertex2f(0.8, -0.8)
    GL.glColor3f(0.0, 0.0, 1.0); GL.glVertex2f(0.0, 0.8)
    GL.glEnd()
    GL.glFinish()

    pixels = GL.glReadPixels(0, 0, WIDTH, HEIGHT, GL.GL_RGB, GL.GL_UNSIGNED_BYTE)
    image = Image.frombytes("RGB", (WIDTH, HEIGHT), pixels).transpose(Image.FLIP_TOP_BOTTOM)

    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    buffer.seek(0)
    key = event.get("output_key", "renders/frame.png")
    s3.upload_fileobj(buffer, event["bucket"], key)
    return {"bucket": event["bucket"], "output_key": key, "renderer": GL.glGetString(GL.GL_RENDERER).decode()}
```

The handler follows these practices:
- **Create the OpenGL context once per worker process** – An EGL context belongs to the process that creates it. The handler therefore creates the context on the first invocation in each worker process and reuses it for later invocations. The `_context_pid` check creates a new context if the handler runs in a process that does not own one. With `PerExecutionEnvironmentMaxConcurrency` set to 1 there is a single worker process, and the context is created once per execution environment.
- **Enumerate the GPU through the EGL device extensions** – EGL\_EXT\_device\_enumeration and EGL\_EXT\_platform\_device give a display for the GPU itself. No X server or Wayland compositor is involved. The EGL pbuffer surface takes the place of a window.
- **Check the renderer** – The response includes GL\_RENDERER, which names the GPU when hardware rendering is active, for example NVIDIA L4/PCIe/SSE2. If it names a software renderer such as llvmpipe, the GPU is not being used.

Build the image and push it to Amazon ECR.

Using AWS CLI:

```bash
aws ecr create-repository --repository-name my-render-function --region us-east-2

aws ecr get-login-password --region us-east-2 | \
  docker login --username AWS --password-stdin 111122223333.dkr.ecr.us-east-2.amazonaws.com

docker build -t my-render-function .
docker tag my-render-function:latest 111122223333.dkr.ecr.us-east-2.amazonaws.com/my-render-function:v1
docker push 111122223333.dkr.ecr.us-east-2.amazonaws.com/my-render-function:v1
```

#### Step 2: Create the function

Using AWS CLI:

```bash
aws lambda create-function \
  --function-name my-render-function \
  --package-type Image \
  --code ImageUri=111122223333.dkr.ecr.us-east-2.amazonaws.com/my-render-function:v1 \
  --role arn:aws:iam::111122223333:role/my-render-function-role \
  --memory-size 4096 \
  --timeout 60 \
  --accelerator-config '{"AcceleratorMemorySize":16}' \
  --capacity-provider-config '{"LambdaManagedInstancesCapacityProviderConfig":{"CapacityProviderArn":"arn:aws:lambda:us-east-2:111122223333:capacity-provider:my-gpu-capacity-provider","PerExecutionEnvironmentMaxConcurrency":1,"ExecutionEnvironmentMemoryGiBPerVCpu":4}}'
```

#### Clean up

Delete the function, then delete the capacity provider if you no longer need it.

Using AWS CLI:

```bash
aws lambda delete-function --function-name my-render-function
aws lambda delete-capacity-provider --capacity-provider-name my-gpu-capacity-provider
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-gpu-media.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-gpu-media.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Omitted: "Example 1: Transcode video with the GPU encoder and decoder" (all of its steps and its clean-up), because a review raised as P0 that its handler runs FFmpeg with `subprocess.run(...)` without a timeout and uploads the output afterwards (https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-execution-environment.html, retrieved 2026-12-02, states that "Lambda Managed Instances does not forcibly terminate your code"), and that its Step 3 runs `publish-version` right after the function is created; the remaining steps depend on that handler.
- Omitted: "Step 3: Publish the function and invoke it" of Example 2 (its text, the `publish-version` / `get-function-configuration` / `invoke` examples and the description of the response), because a review raised as P0 that it runs `publish-version` right after the function is created in Step 2; https://docs.aws.amazon.com/lambda/latest/dg/functions-states.html (retrieved 2026-12-02) lists `PublishVersion` among the operations that "fail while function creation is pending".
- Cleanup: these commands delete resources (`--function-name` / `--capacity-provider-name` / resource IDs scope each deletion); run them only against the resources created in this walkthrough.
- Distinct from: Docker itself (Dockerfile, Buildx) is covered by the `docker` skill; this page covers only Lambda container images built from AWS base images.

## Related

- [README](./README.md)
- [Lambda Managed Instances](./lambda-managed-instances.md)
- [Run inference workloads on GPU-accelerated functions](./lambda-managed-instances-gpu-inference.md)
- [Best practices for GPU-accelerated functions on Lambda Managed Instances](./lambda-managed-instances-gpu-best-practices.md)
