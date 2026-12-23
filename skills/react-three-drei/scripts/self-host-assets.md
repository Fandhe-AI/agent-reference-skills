---
source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/environment.mdx
---

# Self host assets

Commands that replace assets Drei loads from third-party CDNs by default with files you ship yourself.

## Signature / Usage

### Environment maps, matcaps, normal maps and fonts

```sh
npm install @pmndrs/assets
```

The Drei docs combine it with `suspend` from `suspend-react`, which you install yourself:

```shell
npm install suspend-react
```

### Face landmarker files

Links the wasm files and downloads the model into `public/`. Run it from the project root.

Adapted (not in the official docs): the shell prompt `$` is removed from both lines.

```sh
ln -s ../node_modules/@mediapipe/tasks-vision/wasm/ public/tasks-vision-wasm
curl https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task -o public/face_landmarker.task
```

## Notes

- `@pmndrs/assets` replaces `preset` of `Environment`, `useMatcapTexture` and `useNormalTexture`, which are not meant for production.
- Point `FaceLandmarker` to the linked files with `basePath` and `options`, as shown on its reference page.
- Source: https://registry.npmjs.org/@pmndrs/assets/-/assets-1.7.0.tgz (`README.md`, retrieved 2026-12-23)
- Source: https://registry.npmjs.org/suspend-react/-/suspend-react-0.1.3.tgz (`readme.md`, retrieved 2026-12-23)
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/misc/face-landmarker.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Environment](../references/staging/environment.md)
- [MatcapTexture / useMatcapTexture](../references/staging/matcap-texture-use-matcap-texture.md)
- [NormalTexture / useNormalTexture](../references/staging/normal-texture-use-normal-texture.md)
- [FaceLandmarker](../references/misc/face-landmarker.md)
