---
source: https://docs.aws.amazon.com/lambda/latest/dg/microvms-base-image-release-notes.html
---

# Base image release notes

## Signature / Usage

This page lists the changes in each version of the AWS Lambda MicroVMs managed base image. For information about how base image versioning and deprecation works, see [MicroVM base images](https://docs.aws.amazon.com/lambda/latest/dg/microvms-images.html#microvms-images-base-images).

### Version 4

**Released:** November 23, 2026
- **Larger disk space** – Increased available disk space per MicroVM, up to 4x from prior limit. For details, see [MicroVM sizing](https://docs.aws.amazon.com/lambda/latest/dg/microvms-images.html#microvms-images-sizing).

### Version 3

**Released:** November 11, 2026
- **x86\_64 architecture support** – You can now build MicroVM images for the `x86_64` architecture, in addition to `ARM64`. For more information, see [CPU architecture](https://docs.aws.amazon.com/lambda/latest/dg/microvms-images.html#microvms-images-cpu-architecture).

### Version 2

**Released:** November 5, 2026
- **Higher ingress bandwidth limits** – Raised ingress bandwidth limit from 1 MB/s to 2 MB/s per vCPU, with a burst allowance of 10 MB per vCPU.
- **Higher connection limits** – Per-MicroVM concurrent connection and request limits are raised from a flat 8 per vCPU to a floor of 150, plus 50 per additional vCPU, up to a maximum of 600. This change better supports high-concurrency workloads.
- **Live build log streaming** – Output logs during MicroVM image build now stream to CloudWatch Logs in real time, instead of appearing after the build completes. If you build large or multi-stage images, you no longer have to wait for the build to complete before viewing logs.
- **Updated kernel** – Images now run on kernel 6.1.166-24.303.amzn2023.
- **Snapshot and memory optimizations** – Reduced MicroVM image snapshot size by up to 65 MB through optimizing image build artifacts and the memory reclamation process.
- **Error handling** – More comprehensive and verbose error handling and exception reporting.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/microvms-images.html

```bash
# List all managed MicroVM base images
aws lambda-microvms list-managed-microvm-images

# List the versions of a specific managed MicroVM base image
aws lambda-microvms list-managed-microvm-image-versions \
  --image-identifier arn:aws:lambda:{{us-east-1}}:aws:microvm-image:al2023-1
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/microvms-base-image-release-notes.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/microvms-base-image-release-notes.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/microvms-images.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because it lists the managed MicroVM base images, whose versions the page's release notes describe.

## Related

- [microvms](./README.md)
- [MicroVM images](./microvms-images.md)
- [Working with snapshots](./microvms-images-snapshots.md)
- [Create your first Lambda MicroVM](./microvms-getting-started.md)
