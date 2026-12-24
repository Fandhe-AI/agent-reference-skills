# Media and Storage Libraries

Hardware-accelerated media decoding, computer vision (the "Media and vision libraries" category, formerly "Media libraries"), and direct-to-GPU storage I/O libraries in the ROCm stack.

## Signature / Usage

Query the hipFile version, checking both fields of the returned error.

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hipfile/docs/tutorials/get-version.rst

```cpp
/* Runtime version from the shared library */
err = hipFileGetVersion(&major, &minor, &patch);
if (err.err != hipFileSuccess || err.hip_drv_err != hipSuccess)
    return EXIT_FAILURE;
printf("Version from hipFileGetVersion() (major.minor.patch): %u.%u.%u\n",
       major, minor, patch);
```

## Options / Props

| Library | Category | Role |
| --- | --- | --- |
| rocDecode | Media | High-performance SDK for access to video decoding features on AMD GPUs |
| rocJPEG | Media | Library for decoding JPEG images on AMD GPUs |
| RPP | Media (vision) | Computer vision library for AMD processors with HIP or CPU backends (new in 10.1.0; Linux, Instinct, Radeon and Ryzen gfx1150-gfx1153) |
| hipFile | Storage | AMD's Infinity Storage library that provides direct-to-GPU I/O for the ROCm platform |

## Notes

- ROCm Core SDK 10.2.0 (rocDecode 1.12.0, rocJPEG 1.13.0, hipFile 0.6.0, RPP 3.2.0). 10.1.0 shipped rocDecode 1.10.0 / rocJPEG 1.10.0 / hipFile 0.5.0
- AMD documents "Media and vision libraries" (renamed from "Media libraries") and "Storage libraries" as two separate top-level categories; they are combined onto one page here because each currently has a small number of components (3 and 1 respectively)
- RPP (ROCm Performance Primitives) provides GPU-accelerated 2D image and 3D image (voxel) augmentations and other primitives for AI training and inference data pipelines. Package `amdrocm-rpp`
- hipFile 0.5.0 (10.1.0): `hipFileReadAsync()` / `hipFileWriteAsync()` support the fastpath backend (no host bounce-buffer copies; async fastpath operations do not yet retry on the fallback backend if the fastpath fails); Batch I/O API operations are fully supported using an internal thread pool; the stats API `hipFileGetStatsL1/L2/L3()` returns progressively detailed I/O statistics (L1 basic counts, L2 adds I/O size histograms, L3 adds per-GPU breakdowns)
- 10.2.0: rocDecode 1.12.0 adds initial Windows support (vaon12 backend) according to its changelog, although the component table in the same release notes still lists rocDecode as Linux only; rocJPEG 1.13.0 adds `rocJpegGetDecoderCaps` and the `RocJpegDecodeCaps` structure; hipFile 0.6.0 fails asynchronous fastpath I/O over to the fallback backend on `ENODEV` / `EREMOTEIO`, renames CMake options `AIS_*` to `HIPFILE_*` (old names deprecated), documents that fastpath needs a kernel built with `CONFIG_PCI_P2PDMA=y`, and lists known issues (async fastpath performs poorly; Stats API bandwidth is understated under concurrent threads). PyTorch for ROCm supports the `torch.cuda.gds` file I/O APIs through hipFile
- Source: https://rocm.docs.amd.com/en/docs-10.2.0/about/release-notes.html, https://rocm.docs.amd.com/en/docs-10.2.0/components/media-libs.html, https://rocm.docs.amd.com/en/docs-10.2.0/components/storage-libs.html
- hipFile supports Linux on Instinct only
- Known issues (10.2.0): decoding VP9 with rocDecode on MI350 Series might hang the video engine and trigger a full GPU reset (TheRock GitHub issue #10108); decode on MI325X might hang when bursts are separated by idle gaps of about one second or longer
- hipFile is AMD's counterpart to NVIDIA's cuFile / GPUDirect Storage — similar direct-to-GPU storage I/O role but a separate implementation. The CUDA-side cuFile API belongs to the `nvidia-cuda` skill, not this one

## Related

- [Math and Compute Libraries](./math-compute-libraries.md)
- [Core SDK Overview](./core-sdk-overview.md)
