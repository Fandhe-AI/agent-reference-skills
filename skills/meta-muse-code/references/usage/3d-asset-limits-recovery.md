---
source: https://dev.meta.ai/docs/muse-code/asset-generation
---

# 3D asset limits and recovering an interrupted generation

Model limits and how to recover when a generation is interrupted.

## Signature / Usage

If Muse Code reports a job ID, keep it. Ask the agent to check that job or download its completed files before asking for a new generation:

```text
Check the 3D generation job you started. If it completed, download its
files instead of generating another lantern.
```

## Notes

- Each generation creates one static, unrigged object. Rigging, animation and assembling a scene are separate steps after generation.
- Small text and repeated fine details, such as keyboard keys or wheel spokes, can be inaccurate. Ask Muse Code to add those details with geometry or code where your application needs them to be precise.
- Interrupting the Muse Code turn doesn't necessarily cancel a generation already accepted by the service. A failed download doesn't mean model generation failed. Check the existing job before starting another one.
- If the service is busy, let the agent check the existing job rather than repeatedly requesting the same asset. If the reference image is rejected, try a different image or description. If the feature is unavailable in your session, check your subscription sign-in and installed build before changing the request.
- Source: https://dev.meta.ai/docs/muse-code/asset-generation (retrieved 2026-12-07)

## Related

- [3d-asset-creation.md](./3d-asset-creation.md)
